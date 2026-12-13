from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.convert_document import ConvertDocument
from ...models.convert_document_xip_version import ConvertDocumentXipVersion
from ...models.converted_document import ConvertedDocument
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ConvertDocument,
    xip_version: ConvertDocumentXipVersion | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(xip_version, Unset):
        headers["Xip-Version"] = str(xip_version)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/document-conversions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConvertedDocument | Error | None:
    if response.status_code == 200:
        response_200 = ConvertedDocument.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 408:
        response_408 = Error.from_dict(response.json())

        return response_408

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 415:
        response_415 = Error.from_dict(response.json())

        return response_415

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ConvertedDocument | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ConvertDocument,
    xip_version: ConvertDocumentXipVersion | Unset = UNSET,
) -> Response[ConvertedDocument | Error]:
    """Convert a document to a PDF

     Turns a file into a PDF and answers it as an envelope's document, to send as documents[0] of the
    create request. The name's extension says the format, one of .doc .docx .docm .dot .dotx .dotm .rtf
    .txt .htm .html .wpd .xls .xlsx .xlsm .csv .ppt .pptx .pptm .pps .ppsx .pot .potx .jpg .jpeg .png
    .gif .bmp .tif .tiff, and the bytes must be of that kind. The file and the PDF are each at most 25
    MiB, which the request and the answer hold as base64. The answer's name is the file's with .pdf in
    place of its extension. A request sent again converts again. The envelope's document is XipSign's
    copy of this PDF: place the fields by position on its pages.

    Args:
        xip_version (ConvertDocumentXipVersion | Unset):
        body (ConvertDocument):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConvertedDocument | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        xip_version=xip_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ConvertDocument,
    xip_version: ConvertDocumentXipVersion | Unset = UNSET,
) -> ConvertedDocument | Error | None:
    """Convert a document to a PDF

     Turns a file into a PDF and answers it as an envelope's document, to send as documents[0] of the
    create request. The name's extension says the format, one of .doc .docx .docm .dot .dotx .dotm .rtf
    .txt .htm .html .wpd .xls .xlsx .xlsm .csv .ppt .pptx .pptm .pps .ppsx .pot .potx .jpg .jpeg .png
    .gif .bmp .tif .tiff, and the bytes must be of that kind. The file and the PDF are each at most 25
    MiB, which the request and the answer hold as base64. The answer's name is the file's with .pdf in
    place of its extension. A request sent again converts again. The envelope's document is XipSign's
    copy of this PDF: place the fields by position on its pages.

    Args:
        xip_version (ConvertDocumentXipVersion | Unset):
        body (ConvertDocument):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConvertedDocument | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        xip_version=xip_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ConvertDocument,
    xip_version: ConvertDocumentXipVersion | Unset = UNSET,
) -> Response[ConvertedDocument | Error]:
    """Convert a document to a PDF

     Turns a file into a PDF and answers it as an envelope's document, to send as documents[0] of the
    create request. The name's extension says the format, one of .doc .docx .docm .dot .dotx .dotm .rtf
    .txt .htm .html .wpd .xls .xlsx .xlsm .csv .ppt .pptx .pptm .pps .ppsx .pot .potx .jpg .jpeg .png
    .gif .bmp .tif .tiff, and the bytes must be of that kind. The file and the PDF are each at most 25
    MiB, which the request and the answer hold as base64. The answer's name is the file's with .pdf in
    place of its extension. A request sent again converts again. The envelope's document is XipSign's
    copy of this PDF: place the fields by position on its pages.

    Args:
        xip_version (ConvertDocumentXipVersion | Unset):
        body (ConvertDocument):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConvertedDocument | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        xip_version=xip_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ConvertDocument,
    xip_version: ConvertDocumentXipVersion | Unset = UNSET,
) -> ConvertedDocument | Error | None:
    """Convert a document to a PDF

     Turns a file into a PDF and answers it as an envelope's document, to send as documents[0] of the
    create request. The name's extension says the format, one of .doc .docx .docm .dot .dotx .dotm .rtf
    .txt .htm .html .wpd .xls .xlsx .xlsm .csv .ppt .pptx .pptm .pps .ppsx .pot .potx .jpg .jpeg .png
    .gif .bmp .tif .tiff, and the bytes must be of that kind. The file and the PDF are each at most 25
    MiB, which the request and the answer hold as base64. The answer's name is the file's with .pdf in
    place of its extension. A request sent again converts again. The envelope's document is XipSign's
    copy of this PDF: place the fields by position on its pages.

    Args:
        xip_version (ConvertDocumentXipVersion | Unset):
        body (ConvertDocument):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConvertedDocument | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            xip_version=xip_version,
        )
    ).parsed
