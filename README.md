# my-fastapi-template
My FastAPI starter template

## Setup

Clone the repository:

```bash
git clone https://gitlab.llnl.gov/enterprise-knowledge/rdf-lpgx.git
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Install the dependencies:

```bash
make install
```

Create a .env file: Fill in any values that are not set in the example file.

```bash
cp .env.example .env
```

Create SSL certificates:

```bash
make ssl
```

Run the server:

```bash
make run
```