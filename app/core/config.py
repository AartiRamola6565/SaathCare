from pydantic import BaseSettings, Field, AnyUrl


class Settings(BaseSettings):
    app_name: str = Field('SaathCare', env='APP_NAME')
    app_host: str = Field('0.0.0.0', env='APP_HOST')
    app_port: int = Field(8000, env='APP_PORT')
    secret_key: str = Field('change-me', env='SECRET_KEY')

    database_url: str = Field('sqlite:///./saathcare.db', env='DATABASE_URL')

    admin_username: str = Field('admin', env='ADMIN_USERNAME')
    admin_password: str = Field('admin123', env='ADMIN_PASSWORD')
    admin_email: str = Field('admin@saathcare.com', env='ADMIN_EMAIL')

    smtp_host: str = Field('', env='SMTP_HOST')
    smtp_port: int = Field(587, env='SMTP_PORT')
    smtp_user: str = Field('', env='SMTP_USER')
    smtp_password: str = Field('', env='SMTP_PASSWORD')
    mail_from: str = Field('hello@saathcare.com', env='MAIL_FROM')
    mail_from_name: str = Field('SaathCare', env='MAIL_FROM_NAME')
    site_url: AnyUrl = Field('http://localhost:8000', env='SITE_URL')

    class Config:
        env_file = '.env'
        case_sensitive = True


settings = Settings()
