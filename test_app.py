import pytest

from app import app


@pytest.fixture
def client():
    return app.test_client()


class TestHelloEndpoint:
    def test_returns_hello_world(self, client):
        response = client.get("/")
        assert response.status_code == 200
        assert response.data.decode() == "hello world"


class TestListingsEndpoint:
    def test_initial_state_returns_empty_array(self, client):
        response = client.get("/listings")
        assert response.status_code == 200
        assert response.get_json() == []

    # TODO
    # def test_returns_array_of_listings_with_id_street_address_price_status(self, client):
    #     ...

    # TODO
    # filters
