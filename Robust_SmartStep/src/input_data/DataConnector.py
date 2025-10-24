from collections.abc import Iterator


# this is for data typing in run_smartstep usage to forsee other streamers
class DataConnector(Iterator):
    pass


class FileDataConnector(DataConnector):
    def __init__(self, fname: str):
        data = self._read_data(fname)
        self._data_iterator = (vals for _, vals in data.iterrows())
        return

    @staticmethod
    def _read_data(fname: str):
        raise NotImplementedError()

    def __next__(self):
        return next(self._data_iterator)
