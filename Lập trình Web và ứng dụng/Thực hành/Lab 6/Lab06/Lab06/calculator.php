<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Calculator Result</title>
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css">
</head>
<body>
    <div class="container mt-5">
        <h2 class="mb-4">Calculator Result</h2>
        <div class="row">
            <div class="col-md-6 mx-auto">
                <?php
                // Check if form is submitted
                if ($_SERVER["REQUEST_METHOD"] == "POST") {
                    // Retrieve form data
                    $num1 = $_POST["num1"];
                    $num2 = $_POST["num2"];
                    $operation = $_POST["operation"];
                    $result = '';

                    // Perform calculation based on the selected operation
                    switch ($operation) {
                        case "add":
                            $result = $num1 + $num2;
                            break;
                        case "subtract":
                            $result = $num1 - $num2;
                            break;
                        case "multiply":
                            $result = $num1 * $num2;
                            break;
                        case "divide":
                            if ($num2 != 0) {
                                $result = $num1 / $num2;
                            } else {
                                $result = "Error: Division by zero";
                            }
                            break;
                        default:
                            $result = "Invalid operation";
                    }

                    // Display the result
                    echo "<div class='alert alert-success'>Result: {$num1} " . getOperationSymbol($operation) . " {$num2} = {$result}</div>";
                } else {
                    echo "<div class='alert alert-danger'>No data submitted.</div>";
                }

                // Function to get operation symbol
                function getOperationSymbol($operation) {
                    switch ($operation) {
                        case "add":
                            return "+";
                        case "subtract":
                            return "-";
                        case "multiply":
                            return "*";
                        case "divide":
                            return "/";
                        default:
                            return "";
                    }
                }
                ?>
                <a href="calculator.html" class="btn btn-primary">Back to Calculator</a>
            </div>
        </div>
    </div>
</body>
</html>
