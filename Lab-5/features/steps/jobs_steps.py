from behave import given, when, then
from jobs import programmers


@given("вакансии {titles}")
def load(context, titles):
    context.rows = [{"job-name": x} for x in titles.split(", ")]


@when("выполнен отбор")
def select(context):
    context.result = programmers(context.rows)


@then("список равен {expected}")
def check(context, expected):
    assert context.result == expected.split(", "), context.result
