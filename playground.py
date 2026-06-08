import torch

# Force to turn off weights_only to feed old model
original_torch_load = torch.load

def patched_torch_load(*args, **kwargs):
    # Put weights_only to False to accept old model
    if 'weights_only' in kwargs:
        kwargs['weights_only'] = False
    return original_torch_load(*args, **kwargs)

# Change PyTorch function
torch.load = patched_torch_load

# Create a Document from a PDF 
from papermage.recipes import CoreRecipe

recipe = CoreRecipe()
doc = recipe.run(r"D:\Github\AI-Conferences-Journals-Papers\papermage\2301.10140v2.pdf")

# Understanding the Document class 
print(doc.symbols)

for page in doc.pages: 
    print(f'\n=== PAGE: {page.id} === \n\n')
    for row in page.rows: 
        print(row.text)

# Layer available in Document 
print(doc.layers)

# Save Document 
import json 
with open('filename.json', 'w') as f_out: 
    json.dump(doc.to_json(), f_out, indent=4)