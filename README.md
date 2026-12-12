# Telegram Homework Reminder

This is project is made for my personal groups on telegram to remind us all to finish out homework!

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [License](#license)

## Features

- All of these fuctions are made by me
- /add subject task-type specifics due-date
  - To add homework items
- /list
  - To List all pending homework with item-ids
- /done [id]
  - To mark homework done
- Scheduled reminders.
- Fun message Responses t0 (die/gn)

- Used this documentation as a tutorial [See it here!](https://github.com/MasterGroosha/aiogram-3-guide/tree/master/code/01_quickstart/bot)

### Tech Stack

- **Python**
- **Docker**
- **Alembic**
- **SQl**

## Installation

```bash
git clone https://github.com/PratyushM-code/telegram-homework-reminder.git
cd telegram-homework-reminder
uv sync
```

## Usage

[Bot Channel](https://web.telegram.org/a/#9037850531)

## Running Locally

If the bot isn't responding in the Telegram chat (eg. nest is down), you can run it yourself:

- Followed Installation above.

- Create a setting.toml file in the project root with your own bot token and public group chat ID.

- Run database migrations:

```bash
uv run alembic upgrade head
```

- Start the bot:

```bash
uv run python -m bot
```

- Leave the terminal window open Closing it stops the bot.

## Running from release

- Download v1 and extract zip from the Releases page.
- Install uv.
- From inside the extracted folder, install dependencies:
  1. bash
  2. uv sync
- Editing setting.toml alone is not enough to run the bot — you still need to create the database. Follow steps 2–5 under Running Locally above (create setting.toml, run migrations, then start the bot).

!["Screenshoot"](image.png)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

Made with ❤ by [PratyushM-code](https://github.com/PratyushM-code)
