"""Dataset conversion and serialization helpers.

This module provides the main conversion routines `to_json` and
`to_xml`, which turn Ignition Datasets into their JSON or XML string
equivalents, plus `to_jsonobject` and `from_list_of_dicts`, which
translate Datasets to and from native Python structures. It also
includes the internal `_NanoXML` builder used to produce the XML output.
"""

from __future__ import unicode_literals

__all__ = ["from_list_of_dicts", "to_json", "to_jsonobject", "to_xml"]

from typing import Any, List, Optional, Set, Tuple

import system.dataset
import system.date
from com.inductiveautomation.ignition.common import Dataset
from java.util import Date

from incendium.helper.types import AnyStr, DictStringAny


class _NanoXML(object):
    indent = None  # type: AnyStr
    root = None  # type: AnyStr

    def __init__(self, root="root", indent="\t"):
        # type: (AnyStr, AnyStr) -> None
        """Nano XML initializer.

        Args:
            root: The value of the XML root element.
            indent: Character(s) used for indentation.
        """
        super(_NanoXML, self).__init__()
        self.root = root
        self.indent = indent
        self._new_line = "\n"
        self._output = "<{root}>{new_line}".format(
            root=self.root, new_line=self._new_line
        )

    def add_element(self, name):
        # type: (AnyStr) -> None
        """Add an element to the XML document.

        Args:
            name: The name of the element.
        """
        self._output += "{indent}<{name}>{new_line}".format(
            indent=self.indent, name=name, new_line=self._new_line
        )

    def add_sub_element(self, name, value):
        # type: (AnyStr, AnyStr) -> None
        """Add a sub element to an element.

        Args:
            name: The name of the sub element.
            value: The value of the sub element.
        """
        self._output += "{indent}<{name}>{value}</{name}>{new_line}".format(
            indent=self.indent * 2,
            value=value,
            new_line=self._new_line,
            name=name,
        )

    def close_element(self, name):
        # type: (AnyStr) -> None
        """Close element.

        Args:
            name: The name of the element.
        """
        self._output += "{indent}</{name}>{new_line}".format(
            indent=self.indent, name=name, new_line=self._new_line
        )

    def to_string(self):
        # type: () -> AnyStr
        """Return the string representation of the XML document.

        Returns:
            The string representation of the XML document.
        """
        self._output += "</{}>".format(self.root)
        return self._output


def _format_object(obj):
    # type: (Any) -> Any
    """Format the object.

    Args:
        obj: The value to format.

    Returns:
        The representation of the object.
    """
    _obj = obj
    if isinstance(obj, Dataset):
        _obj = _to_jsonobject(obj)
    return _obj


def _format_value(obj, header=""):
    # type: (Any, AnyStr) -> AnyStr
    """Format the value to be properly represented in JSON.

    Args:
        obj: The value to format.
        header: Column name used for nested Datasets.

    Returns:
        The string representation of the value.
    """
    _obj = ""
    if obj is None:
        _obj = "null"
    elif isinstance(obj, basestring):
        _obj = '"{}"'.format(obj)
    elif isinstance(obj, Date):
        _obj = '"{}"'.format(system.date.format(obj, "yyyy-MM-dd'T'HH:mm:ss.SSSXXX"))
    elif isinstance(obj, Dataset):
        _obj = _to_json(obj, header, False)
    else:
        _obj = "{!r}".format(obj)
    return _obj


def _format_json_bounds(root, is_root):
    # type: (Optional[AnyStr], bool) -> Tuple[AnyStr, AnyStr]
    """Return the opening and closing strings of a JSON representation.

    Args:
        root: The value of the header.
        is_root: True if we are at the root, False otherwise.

    Returns:
        A tuple containing the opening and closing strings.
    """
    if root is None:
        return "[", "]"
    if is_root:
        return '{{"{}":['.format(root), "]}"
    return '"{}":['.format(root), "]"


def _format_json_row(row, headers):
    # type: (Any, List[AnyStr]) -> AnyStr
    """Format a Dataset row as a JSON object string.

    Args:
        row: The row to format.
        headers: The names of the row's columns.

    Returns:
        The row as a JSON object string.
    """
    parts = []
    for header in headers:
        val = _format_value(row[header], header)
        if isinstance(row[header], Dataset):
            parts.append(val)
        else:
            parts.append('"{}":{}'.format(header, val))
    return "{" + ",".join(parts) + "}"


def _format_json_rows(dataset, headers):
    # type: (Dataset, List[AnyStr]) -> AnyStr
    """Format the rows of a Dataset as a JSON array body.

    Args:
        dataset: The input dataset.
        headers: The names of the dataset's columns.

    Returns:
        The rows as a comma-separated JSON array body.
    """
    return ",".join(_format_json_row(row, headers) for row in dataset)


def _to_json(dataset, root=None, is_root=True):
    # type: (Dataset, Optional[AnyStr], bool) -> AnyStr
    """Return a string JSON representation of the Dataset.

    Private function.

    Args:
        dataset: The input dataset.
        root: The value of the header.
        is_root: True if we are at the root, False otherwise. Optional.

    Returns:
        The string JSON representation of the dataset.
    """
    prefix, suffix = _format_json_bounds(root, is_root)
    rows = _format_json_rows(dataset, dataset.getColumnNames())
    return prefix + rows + suffix


def _to_jsonobject(dataset):
    # type: (Dataset) -> List[DictStringAny]
    """Convert a Dataset into a Python list of dictionaries.

    Args:
        dataset: The input dataset.

    Returns:
        The Dataset as a Python object.
    """
    data = []
    headers = dataset.getColumnNames()
    row_count = dataset.getRowCount()

    for i in range(row_count):
        row_dict = {
            header: _format_object(dataset.getValueAt(i, header)) for header in headers
        }
        data.append(row_dict)

    return data


def from_list_of_dicts(list_of_dicts):
    # type: (List[DictStringAny]) -> Dataset
    """Safely convert a list of Python dictionaries into a Dataset.

    Args:
        list_of_dicts: The list of dictionaries.

    Returns:
        A Dataset representation of the list of dictionaries.
    """
    keys_set = set()  # type: Set[AnyStr]
    headers = list(keys_set.union(*(d.keys() for d in list_of_dicts)))
    data = []
    for dict_ in list_of_dicts:
        row = []
        for header in headers:
            if header in dict_.keys():
                row.append(dict_[header])
            else:
                row.append(None)
        data.append(row)
    return system.dataset.toDataSet(headers, data)


def to_json(dataset, root=None):
    # type: (Dataset, Optional[AnyStr]) -> AnyStr
    """Return a string JSON representation of the Dataset.

    Args:
        dataset: The input dataset.
        root: The value of the root. Optional.

    Returns:
        The string JSON representation of the dataset.
    """
    return _to_json(dataset, root)


def to_jsonobject(dataset):
    # type: (Dataset) -> List[DictStringAny]
    """Convert a Dataset into a Python list of dictionaries.

    Args:
        dataset: The input dataset.

    Returns:
        The Dataset as a Python object.
    """
    return _to_jsonobject(dataset)


def to_xml(dataset, root="root", element="row", indent="\t"):
    # type: (Dataset, AnyStr, AnyStr, AnyStr) -> AnyStr
    r"""Return a string XML representation of the Dataset.

    Args:
        dataset: The input dataset.
        root: The value of the root. If not provided, it defaults to
            "root". Optional.
        element: The value of the row. If not provided, it defaults to
            "row". Optional.
        indent: Current indentation. If not provided, it defaults to
            "\t". Optional.

    Returns:
        The string XML representation of the dataset.
    """
    headers = dataset.getColumnNames()
    row_count = dataset.getRowCount()
    xml = _NanoXML(root, indent)

    for i in range(row_count):
        xml.add_element(element)
        for header in headers:
            xml.add_sub_element(header, dataset.getValueAt(i, header))
        xml.close_element(element)

    return xml.to_string()
