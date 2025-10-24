from src.input_data.Android import AndroidInput, AndroidFileDataConnector
from src.input_data.ULISS import ULISSFileDataConnector

input_connector = {
    "android": AndroidFileDataConnector,
    "uliss": ULISSFileDataConnector
}

input_transformer = {"android": AndroidInput}
