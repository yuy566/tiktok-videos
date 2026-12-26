# Brainrot Base — игра для Roblox

Покупаешь брайнротов на дорожке, они стоят на базе и приносят деньги, на деньги покупаешь более редких.

## Запуск
1. Откройте `BrainrotBase.rbxl` в Roblox Studio и нажмите **Play** (F5).
2. Публикация: **File → Publish to Roblox**.
3. В настройках игры поставьте **Max Players = 8** (столько баз на карте).
4. Чтобы сохранения работали и при тесте в Studio: **Game Settings → Security → Enable Studio Access to API Services**. В опубликованной игре они работают и без этого.

## Что где
- `src/shared/Config.luau` — персонажи, цены, доход, шансы, скорость дорожки
- `src/server/Economy.luau` — правила покупки и продажи
- `src/server/Main.server.luau` — игроки, сохранения, дорожка
- `src/server/World.luau`, `Figure.luau` — карта и фигурки
- `src/client/init.client.luau` — интерфейс и движение по дорожке

Сборка: `rojo build -o BrainrotBase.rbxl`. Проверка логики: `lune run tests/run.luau`.
