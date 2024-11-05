from collections import OrderedDict

from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination

class APIPagination(PageNumberPagination):
    page_size_query_param = "size"

    def get_paginated_response(self, data):
        pagination_data = OrderedDict(
            [
                ("count", self.page.paginator.count),
                ("page", self.page.number),
                ("page_size", self.page.paginator.per_page),
                ("total_pages", self.page.paginator.num_pages),
                ("next", self.get_next_link()),
                ("next_page_number", self.__get_next_page_number()),
                ("previous", self.get_previous_link()),
                ("previous_page_number", self.__get_previous_page_number()),
            ]
        )
        data_dict = OrderedDict(
            [
                ("paginator", pagination_data),
                ("results", data),
            ]
        )
        return Response(
            OrderedDict(
                [
                    ("status", True),
                    ("message", "Successfully retrieved data"),
                    ("data", data_dict),
                ]
            )
        )

    def __get_next_page_number(self):
        return self.page.next_page_number() if self.page.has_next() else None

    def __get_previous_page_number(self):
        return self.page.previous_page_number() if self.page.has_previous() else None

    def get_paginated_response_schema(self, schema):
        return {
            "type": "object",
            "properties": {
                "status": {"type": "boolean", "example": True},
                "message": {"type": "string", "example": "Successfully retrieved data"},
                "data": {
                    "type": "object",
                    "properties": {
                        "paginator": {
                            "type": "object",
                            "properties": {
                                "count": {
                                    "type": "integer",
                                    "example": 123,
                                },
                                "page": {"type": "integer", "example": 1},
                                "page_size": {"type": "integer", "example": 10},
                                "total_pages": {"type": "integer", "example": 123},
                                "next_page_number": {
                                    "type": "integer",
                                    "nullable": True,
                                    "example": 4,
                                },
                                "next": {
                                    "type": "string",
                                    "nullable": True,
                                    "format": "uri",
                                    "example": "http://api.example.org/accounts/?{page_query_param}=4".format(
                                        page_query_param=self.page_query_param
                                    ),
                                },
                                "previous": {
                                    "type": "string",
                                    "nullable": True,
                                    "format": "uri",
                                    "example": "http://api.example.org/accounts/?{page_query_param}=2".format(
                                        page_query_param=self.page_query_param
                                    ),
                                },
                                "previous_page_number": {
                                    "type": "integer",
                                    "nullable": True,
                                    "example": 2,
                                },
                            },
                        },
                        "results": schema,
                    },
                },
            },
        }
