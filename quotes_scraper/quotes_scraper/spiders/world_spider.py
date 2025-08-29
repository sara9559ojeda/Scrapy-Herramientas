import scrapy

class WorldPopulationSpider(scrapy.Spider):
    name = "world_population"
    start_urls = ["https://www.worldometers.info/world-population/world-population-by-year/"]

    def parse(self, response):
    
        rows = response.css("table tbody tr")

        for row in rows:
            year = row.css("td:nth-child(1)::text").get()
            population = row.css("td:nth-child(2)::text").get()
            yearly_change = row.css("td:nth-child(3)::text").get()
            median_age = row.css("td:nth-child(6)::text").get() 

            if year:
                year = year.strip()
            if population:
                population = population.strip()
            if yearly_change:
                yearly_change = yearly_change.strip()
            if median_age:
                median_age = median_age.strip()

            yield {
                "year": year,
                "population": population,
                "yearly_change": yearly_change,
                "median_age": median_age,
            }
