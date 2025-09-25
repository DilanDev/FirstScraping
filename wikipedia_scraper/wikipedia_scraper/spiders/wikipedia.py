import scrapy

class WikipediaSpider(scrapy.Spider):
    name = "wikipedia"
    allowed_domains = ["wikipedia.org"]
    start_urls = ["https://wikipedia.org"]

    def start_requests(self):
       url = "https://es.wikipedia.org/wiki/Halo:_Combat_Evolved"
       yield scrapy.Request(url, callback=self.parse) 

    def parse(self, response):
        titulo = response.css('h1#firstHeading span.mw-page-titulo-main::text').get()

        if not titulo:
            titulo = response.css('h1.firstHeading span::text').get()
        
        if not titulo:
            titulo = response.xpath('//h1[@id="firstHeading"]//span[@class="mw-page-titulo-main"]/text()').get()

        obtenerTitulo = titulo.strip() if titulo else None

        yield {
            'titulo': obtenerTitulo, 
            'url': response.url,
        }
        
