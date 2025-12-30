# FlexOLMo Checkpoint Structure Investigation
# Goal: Confirm expert weight naming and identify public vs domain expert

# PART 1: Dump weight structure from one checkpoint
from transformers import AutoModelForCausalLM

model = AutoModelForCausalLM.from_pretrained(
    "allenai/Flex-math-2x7B-1T",
    torch_dtype="auto",
    device_map="cpu"  # don't need GPU for this
)

# Print all MLP/expert-related keys from layer 0
print("=== Layer 0 MLP structure ===")
for key in sorted(model.state_dict().keys()):
    if "layers.0.mlp" in key or "layers.0.block_sparse_moe" in key:
        print(f"{key}: {model.state_dict()[key].shape}")

# PART 2: Compare expert 0 across two domain checkpoints
# If expert 0 is public, weights should be identical
import torch

model_math = AutoModelForCausalLM.from_pretrained(
    "allenai/Flex-math-2x7B-1T", torch_dtype=torch.float32, device_map="cpu"
)
model_code = AutoModelForCausalLM.from_pretrained(
    "allenai/Flex-code-2x7B-1T", torch_dtype=torch.float32, device_map="cpu"
)

# Check one weight from each expert
layer = 0
for expert_idx in [0, 1]:
    # Adjust key pattern based on Part 1 output
    key = f"model.layers.{layer}.mlp.experts.{expert_idx}.gate_proj.weight"

    w_math = model_math.state_dict().get(key)
    w_code = model_code.state_dict().get(key)

    if w_math is not None and w_code is not None:
        match = torch.allclose(w_math, w_code, atol=1e-6)
        print(f"Expert {expert_idx}: {'MATCH (public)' if match else 'DIFFER (domain)'}")
    else:
        print(f"Key not found: {key}")
        print("Available keys with 'expert':")
        for k in model_math.state_dict().keys():
            if "expert" in k.lower() and "layers.0" in k:
                print(f"  {k}")
        break
