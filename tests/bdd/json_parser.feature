Feature: JSON parser CLI
  As a developer
  I want to validate and pretty-print JSON from a file or stdin
  So that malformed input fails with a nonzero exit code

  Scenario: Valid JSON is pretty-printed
    Given the input {"a": 1, "b": [true, null]}
    When I run the parser
    Then the output parses to the same value

  Scenario: Invalid JSON fails cleanly
    Given the input {"bad":}
    When I run the parser
    Then the exit code is nonzero
