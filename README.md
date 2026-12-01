# Telegram Homework Reminder

This is project is made for my personal groups on telegram to remind us all to finish out homework!

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [License](#license)

## Features

- /add subject task-type specifics due-date
  - To add homework items
- /list
  - To List all pending homework with item-ids
- /done [id]
  - To mark homework done
- Scheduled reminders.
- Fun message Responses t0 (die/gn)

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

1. Followed Installation above.

2. Create a setting.toml file in the project root with your own bot token and public group chat ID.

3. Run database migrations:

```bash
uv run alembic upgrade head
```

1. Start the bot:

```bash
uv run python -m bot
```

1. Leave the terminal window open Closing it stops the bot.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

Made with ❤ by [PratyushM-code](https://github.com/PratyushM-code)
