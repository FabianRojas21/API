-- Cambia la clave antes de ejecutar. No la subas al repositorio.
CREATE USER IF NOT EXISTS 'api_user'@'localhost' IDENTIFIED BY 'CAMBIA_ESTA_CLAVE';
GRANT ALL PRIVILEGES ON api.* TO 'api_user'@'localhost';
FLUSH PRIVILEGES;
