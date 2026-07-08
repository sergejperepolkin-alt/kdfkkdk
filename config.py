from pydantic_settings import BaseSettings

class Cfg(BaseSettings):
    BOT_TOKEN: str
    OWNER_IDS: str = ""
    LOG_CHAT_ID: int
    SDACHA_ID: int
    CHANNEL_ID: int
    CHANNEL_LINK: str
    VIPLATA_ID: int

    REF_REWARD: float = 2.00
    SUBMIT_REWARD: float = 10.00



    PG_HOST: str = "localhost"
    PG_PORT: int = 5437
    PG_USER: str = "bln_svc_usr"
    PG_PASS: str = ""
    PG_DB: str = "xk7vbl_core"

    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6383
    REDIS_PASS: str = ""

    @property
    def owner_list(self):
        return [int(x.strip()) for x in self.OWNER_IDS.split(',') if x.strip()]

    @property
    def pg_dsn(self):
        return f"postgresql://{self.PG_USER}:{self.PG_PASS}@{self.PG_HOST}:{self.PG_PORT}/{self.PG_DB}"

    @property
    def redis_url(self):
        if self.REDIS_PASS:
            return f"redis://:{self.REDIS_PASS}@{self.REDIS_HOST}:{self.REDIS_PORT}/0"
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}/0"

    class Config:
        env_file = ".env"

cfg = Cfg()
