# Travel Time

Travel Time is a web application for calculating travel distances and times between multiple locations, leveraging modern mapping and data tools.

## Features
- Calculate travel time and distance between multiple starting points and a destination
- Save frequently used addresses under custom aliases
- User authentication and management via Supabase
- Interactive maps powered by [Mapbox](https://www.mapbox.com/)
- Fast routing using [Open Source Routing Machine (OSRM)](https://project-osrm.org/)

## Tech Stack
- FastHTML (for server-side rendering and templating)
- Supabase (user management, database)
- Polars & Arrow (data processing and analytics)
- Mapbox (maps and geocoding)
- OSRM (routing engine)

## Getting Started

1. **Clone the repository:**
	```bash
	git clone https://github.com/Denvernoell/travel-time.git
	cd travel-time
	```

2. **Install dependencies:**
	 - Use [uv](https://github.com/astral-sh/uv) for Python library management:
		 ```bash
		 uv pip install -r requirements.txt
		 ```
	 - (Add any other install instructions here, e.g., `npm install` for JS dependencies)

3. **Set up environment variables:**
	- Copy `.env` and fill in your Supabase and Mapbox credentials.

4. **Run locally:**
	```bash
	railway run <your-start-command>
	```

## Environment Variables
See `.env` for required variables:
- `SUPABASE_URL`
- `SUPABASE_ANON_KEY`
- (Add any others as needed)

## Deployment
- Deploy easily to [Railway](https://railway.app/) and manage secrets using Railway's environment variable management.

## Contributing
Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

## License
MIT