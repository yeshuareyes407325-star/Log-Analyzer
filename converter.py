import json
def flatten_json_file(input_filename, output_filename):
    print(f"Reading data from {input_filename}...")
    
    with open(input_filename, 'r') as infile:
        giant_array = json.load(infile)

    with open(output_filename, 'w') as outfile:
        for log_object in giant_array:
            outfile.write(json.dumps(log_object) + '\n')

    print(f"Success! Flattened data saved to {output_filename}.")
    
    return output_filename