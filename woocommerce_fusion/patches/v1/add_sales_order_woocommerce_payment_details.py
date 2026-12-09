from __future__ import unicode_literals

from woocommerce_fusion.install import add_custom_fields_to_sales_order


def execute():
	"""Add WooCommerce payment method ID and transaction ID fields to Sales Order."""
	add_custom_fields_to_sales_order()
