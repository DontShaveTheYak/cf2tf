from pathlib import Path

from cf2tf.convert import find_section, normalize_section_heading, props_to_args
from cf2tf.terraform import doc_file
from cf2tf.terraform.blocks import Block

ACMPCA_DOC = Path("/tmp/terraform_src/website/docs/r/acmpca_certificate.html.markdown")
LB_DOC = Path("/tmp/terraform_src/website/docs/r/lb.html.markdown")


def test_normalize_section_heading():
    assert normalize_section_heading("### validity block") == "validity"
    assert normalize_section_heading("### `access_logs` Block") == "access_logs"
    assert normalize_section_heading("## Argument Reference") == "Argument Reference"


def test_find_section_matches_nested_block_headings():
    # Regression for #378: headings such as "### validity block" were never matched.
    assert find_section("validity", ACMPCA_DOC)
    assert find_section("access_logs", LB_DOC)


def test_validity_is_rendered_as_nested_block():
    docs_path = ACMPCA_DOC
    valid_arguments, _ = doc_file.parse_attributes(docs_path)
    args = props_to_args(
        {"Validity": {"Type": "YEARS", "Value": 10}}, valid_arguments, docs_path
    )
    validity = args["validity"]
    assert isinstance(validity, Block)
    assert dict(validity.arguments) == {"type": "YEARS", "value": 10}
