import asyncpg
from config import cfg

INIT_SQL = """
CREATE TABLE IF NOT EXISTS polzovateli (
    id BIGINT PRIMARY KEY,
    username TEXT,
    polnoe_imya TEXT,
    rol TEXT DEFAULT 'sdatchik',
    balans NUMERIC(10,2) DEFAULT 0,
    vyvedeno NUMERIC(10,2) DEFAULT 0,
    referer_id BIGINT,
    priglasil INTEGER DEFAULT 0,
    zarabotal NUMERIC(10,2) DEFAULT 0,
    sozdan_v TIMESTAMPTZ DEFAULT NOW()
);

CREATE SEQUENCE IF NOT EXISTS zayavki_num START 1;

CREATE TABLE IF NOT EXISTS zayavki (
    id INTEGER DEFAULT nextval('zayavki_num') PRIMARY KEY,
    telefon TEXT NOT NULL,
    tip TEXT NOT NULL,
    status TEXT DEFAULT 'ochered',
    sdatchik_id BIGINT REFERENCES polzovateli(id),
    operator_id BIGINT,
    prichina_otmeny TEXT,
    msg_id_kanal BIGINT,
    sozdan_v TIMESTAMPTZ DEFAULT NOW(),
    obnovlen_v TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS vyplaty (
    id SERIAL PRIMARY KEY,
    polzovatel_id BIGINT REFERENCES polzovateli(id),
    summa NUMERIC(10,2) NOT NULL,
    status TEXT DEFAULT 'ochered',
    admin_id BIGINT,
    msg_id_kanal BIGINT,
    sozdan_v TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS nastroiki (
    klyuch TEXT PRIMARY KEY,
    znachenie TEXT NOT NULL
);


"""

pool: asyncpg.Pool = None

async def init_db():
    global pool
    pool = await asyncpg.create_pool(cfg.pg_dsn, min_size=2, max_size=10)
    async with pool.acquire() as conn:
        await conn.execute(INIT_SQL)

def get_pool():
    return pool


async def sozdat_polzovatelya(uid, username, polnoe_imya, referer_id=None):
    async with pool.acquire() as conn:
        sushchestvuet = await conn.fetchval("SELECT 1 FROM polzovateli WHERE id=$1", uid)
        await conn.execute("""
            INSERT INTO polzovateli (id, username, polnoe_imya, referer_id)
            VALUES ($1,$2,$3,$4)
            ON CONFLICT (id) DO UPDATE SET username=$2, polnoe_imya=$3
        """, uid, username, polnoe_imya, referer_id)
        if not sushchestvuet and referer_id:
            await conn.execute("UPDATE polzovateli SET priglasil = priglasil + 1 WHERE id=$1", referer_id)


async def poluchit_polzovatelya(uid):
    async with pool.acquire() as conn:
        return await conn.fetchrow("SELECT * FROM polzovateli WHERE id=$1", uid)


async def sozdat_zayavku(telefon, tip, sdatchik_id):
    async with pool.acquire() as conn:
        row = await conn.fetchrow("""
            INSERT INTO zayavki (telefon, tip, sdatchik_id)
            VALUES ($1,$2,$3)
            RETURNING id
        """, telefon, tip, sdatchik_id)
        return row['id']


async def poluchit_zayavku(zid):
    async with pool.acquire() as conn:
        return await conn.fetchrow("SELECT * FROM zayavki WHERE id=$1", zid)


async def obnovit_status(zid, status, operator_id=None):
    async with pool.acquire() as conn:
        if operator_id:
            await conn.execute("""
                UPDATE zayavki SET status=$2, operator_id=$3, obnovlen_v=NOW()
                WHERE id=$1
            """, zid, status, operator_id)
        else:
            await conn.execute("UPDATE zayavki SET status=$2, obnovlen_v=NOW() WHERE id=$1", zid, status)

        if status == 'zavershena':
            row = await conn.fetchrow("""
                SELECT z.sdatchik_id, p.referer_id 
                FROM zayavki z 
                JOIN polzovateli p ON z.sdatchik_id = p.id 
                WHERE z.id = $1
            """, zid)
            if row:
                db_submit = await conn.fetchval("SELECT znachenie FROM nastroiki WHERE klyuch='submit_reward'")
                submit_reward = float(db_submit) if db_submit is not None else 10.00

                await conn.execute("""
                    UPDATE polzovateli 
                    SET balans = balans + $2 
                    WHERE id = $1
                """, row['sdatchik_id'], submit_reward)

                if row['referer_id']:
                    db_ref = await conn.fetchval("SELECT znachenie FROM nastroiki WHERE klyuch='ref_reward'")
                    ref_reward = float(db_ref) if db_ref is not None else 2.00

                    await conn.execute("""
                        UPDATE polzovateli 
                        SET balans = balans + $2, zarabotal = zarabotal + $2 
                        WHERE id = $1
                    """, row['referer_id'], ref_reward)





async def zapisat_prichinu(zid, prichina):
    async with pool.acquire() as conn:
        await conn.execute("UPDATE zayavki SET prichina_otmeny=$2, obnovlen_v=NOW() WHERE id=$1", zid, prichina)


async def zapisat_msg_kanal(zid, msg_id):
    async with pool.acquire() as conn:
        await conn.execute("UPDATE zayavki SET msg_id_kanal=$2 WHERE id=$1", zid, msg_id)


async def operator_v_rabote(operator_id):
    async with pool.acquire() as conn:
        row = await conn.fetchrow("SELECT id FROM zayavki WHERE operator_id=$1 AND status='v_rabote'", operator_id)
        return row is not None


async def vzyal_zayavku(zid, operator_id):
    async with pool.acquire() as conn:
        row = await conn.fetchrow("""
            UPDATE zayavki SET status='v_rabote', operator_id=$2, obnovlen_v=NOW()
            WHERE id=$1 AND status='ochered'
            RETURNING id
        """, zid, operator_id)
        return row is not None


async def ustanovit_rol(uid, rol):
    async with pool.acquire() as conn:
        await conn.execute("UPDATE polzovateli SET rol=$2 WHERE id=$1", uid, rol)


async def statistika():
    async with pool.acquire() as conn:
        total = await conn.fetchval("SELECT COUNT(*) FROM zayavki")
        ochered = await conn.fetchval("SELECT COUNT(*) FROM zayavki WHERE status='ochered'")
        v_rabote = await conn.fetchval("SELECT COUNT(*) FROM zayavki WHERE status='v_rabote'")
        zaversheny = await conn.fetchval("SELECT COUNT(*) FROM zayavki WHERE status='zavershena'")
        otmeneny = await conn.fetchval("SELECT COUNT(*) FROM zayavki WHERE status='otmenena'")
        polzovateli = await conn.fetchval("SELECT COUNT(*) FROM polzovateli")
        operatory = await conn.fetchval("SELECT COUNT(*) FROM polzovateli WHERE rol='operator'")
        return {
            'total': total, 'ochered': ochered, 'v_rabote': v_rabote,
            'zaversheny': zaversheny, 'otmeneny': otmeneny,
            'polzovateli': polzovateli, 'operatory': operatory
        }


async def vse_polzovateli_id():
    async with pool.acquire() as conn:
        rows = await conn.fetch("SELECT id FROM polzovateli")
        return [r['id'] for r in rows]


async def sozdat_vyplatu(uid, summa):
    async with pool.acquire() as conn:
        await conn.execute("UPDATE polzovateli SET balans = balans - $2 WHERE id=$1", uid, summa)
        row = await conn.fetchrow("""
            INSERT INTO vyplaty (polzovatel_id, summa)
            VALUES ($1, $2)
            RETURNING id
        """, uid, summa)
        return row['id']


async def poluchit_vyplatu(pid):
    async with pool.acquire() as conn:
        return await conn.fetchrow("SELECT * FROM vyplaty WHERE id=$1", pid)


async def vzyal_vyplatu(pid, admin_id):
    async with pool.acquire() as conn:
        row = await conn.fetchrow("""
            UPDATE vyplaty SET status='v_rabote', admin_id=$2
            WHERE id=$1 AND status='ochered'
            RETURNING id
        """, pid, admin_id)
        return row is not None


async def otmenit_vzyatie_vyplaty(pid):
    async with pool.acquire() as conn:
        await conn.execute("UPDATE vyplaty SET status='ochered', admin_id=NULL WHERE id=$1", pid)


async def zavershit_vyplatu(pid):
    async with pool.acquire() as conn:
        row = await conn.fetchrow("""
            UPDATE vyplaty SET status='vyplacheno'
            WHERE id=$1 AND status='v_rabote'
            RETURNING polzovatel_id, summa
        """, pid)
        if row:
            await conn.execute("""
                UPDATE polzovateli 
                SET vyvedeno = vyvedeno + $2 
                WHERE id=$1
            """, row['polzovatel_id'], row['summa'])
            return row
        return None


async def zapisat_msg_vyplaty(pid, msg_id):
    async with pool.acquire() as conn:
        await conn.execute("UPDATE vyplaty SET msg_id_kanal=$2 WHERE id=$1", pid, msg_id)


async def poluchit_nastroiku(klyuch, default):
    async with pool.acquire() as conn:
        val = await conn.fetchval("SELECT znachenie FROM nastroiki WHERE klyuch=$1", klyuch)
        return val if val is not None else default


async def ustanovit_nastroiku(klyuch, znachenie):
    async with pool.acquire() as conn:
        await conn.execute("""
            INSERT INTO nastroiki (klyuch, znachenie)
            VALUES ($1, $2)
            ON CONFLICT (klyuch) DO UPDATE SET znachenie=$2
        """, klyuch, str(znachenie))


