from glider import *


def erc20():
    """
    @title: ERC20 labels.
    @description: The query finds most of the ERC20 tokens by utilizing common heuristics, such as contract names in popular libraries, function names, and logic.
    @tags: ERC20, Tokens.
    @author: aviggiano.
    @references: https://eips.ethereum.org/EIPS/eip-20.
    """

    names = [
        "totalSupply",
        "balanceOf",
        "transfer",
        "transferFrom",
        "approve",
        "allowance",
    ]

    return Contracts().with_all_function_names(names)
