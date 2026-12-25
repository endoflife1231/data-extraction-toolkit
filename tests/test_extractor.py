from data_extraction_toolkit.extractor import extract_records


def test_extract_records_reads_text_and_absolute_links():
    html = """
    <main>
      <article class="product">
        <h2><a href="/item/1"> Product One </a></h2>
        <span class="price">$12.50</span>
      </article>
      <article class="product">
        <h2><a href="https://shop.example/item/2">Product Two</a></h2>
        <span class="price">$18.00</span>
      </article>
    </main>
    """
    config = {
        "url": "https://shop.example/catalog",
        "items_selector": "article.product",
        "fields": {
            "name": {"selector": "h2 a", "attribute": "text"},
            "url": {"selector": "h2 a", "attribute": "href"},
            "price": {"selector": ".price", "attribute": "text"},
        },
    }

    assert extract_records(html, config) == [
        {
            "name": "Product One",
            "url": "https://shop.example/item/1",
            "price": "$12.50",
        },
        {
            "name": "Product Two",
            "url": "https://shop.example/item/2",
            "price": "$18.00",
        },
    ]


def test_missing_field_returns_empty_string():
    html = '<article class="product"><h2>Only a title</h2></article>'
    config = {
        "url": "https://example.com",
        "items_selector": "article.product",
        "fields": {"price": {"selector": ".price"}},
    }

    assert extract_records(html, config) == [{"price": ""}]
