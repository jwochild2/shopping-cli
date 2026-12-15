from shoppingcli import CheckoutPipeline, create_discount_applier, create_tax_calculator


def test_process_applies_discount_before_delivery(items, add_delivery):
    discount = create_discount_applier(10)
    pipeline = CheckoutPipeline([discount, add_delivery])
    result = pipeline.process(items)
    assert [item["price"] for item in result] == [550, 370]


def test_len_counts_operations():
    pipeline = CheckoutPipeline([create_discount_applier(10), create_tax_calculator(0.2)])
    assert len(pipeline) == 2


def test_iter_keeps_operation_order():
    discount = create_discount_applier(10)
    tax = create_tax_calculator(0.2)
    pipeline = CheckoutPipeline([discount, tax])
    assert list(pipeline) == [discount, tax]


def test_pipeline_copies_operations():
    operations = [create_discount_applier(10)]
    pipeline = CheckoutPipeline(operations)
    operations.clear()
    assert len(pipeline) == 1


def test_process_records_step(items, journal):
    pipeline = CheckoutPipeline([create_tax_calculator(0.2)])
    pipeline.process(items)
    assert "[pipeline] 1 add_tax ->" in journal.text
