# FirstScraping - Wikipedia Scraper

This project is a Scrapy-based web scraper designed to extract information from Wikipedia.

## Features

- Scrapes data from Wikipedia pages.
- Outputs the results in JSON format.

## Directory Structure

- `wikipedia_scraper/`
  - `scrapy.cfg` &mdash; Scrapy project configuration.
  - `resultado.json` &mdash; Example output file.
  - `wikipedia_scraper/` &mdash; Scrapy spider and related Python code.

## Requirements

No extra installation is required if you are using the provided virtual Python environment.

## Usage

To run the Wikipedia scraper and save the results to `result.json`, use the following command:

```bash
scrapy crawl wikipedia -o result.json
```

This will execute the spider named `wikipedia` and output the results in JSON format.

## Output

The scraped data will be saved in `result.json` in the directory from which you run the command.

## License

This project is open source and available under the [MIT License](LICENSE).
