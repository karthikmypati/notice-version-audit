# Notice Version Audit

Find participants needing an updated notice by comparing their latest acknowledged integer version with the required version for their product.

Use synthetic or approved local data. Keep real logs, identifiers and credentials out of version control. This is a focused review aid, and its results require human verification.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
{
  "required": {
    "shop": 3
  },
  "members": [
    [
      "u1",
      "shop"
    ],
    [
      "u2",
      "shop"
    ]
  ],
  "seen": [
    [
      "u1",
      "shop",
      2
    ],
    [
      "u1",
      "shop",
      3
    ]
  ]
}
~~~

## Expected output

~~~json
[
  [
    "u2",
    "shop",
    3
  ]
]
~~~

## Second case

For this input

~~~json
{
  "required": {
    "app": 2
  },
  "members": [
    [
      "a",
      "app"
    ]
  ],
  "seen": [
    [
      "a",
      "app",
      1
    ]
  ]
}
~~~

the result is

~~~json
[
  [
    "a",
    "app",
    2
  ]
]
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.
