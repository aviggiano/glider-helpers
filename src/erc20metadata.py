from glider import *


def erc20metadata():
    """
    @title: ERC20 metadata labels.
    @description: The query finds most of the ERC20 tokens by utilizing common heuristics, such as contract names in popular libraries, function names, and logic.
    @tags: ERC20, Tokens.
    @author: aviggiano.
    @references: https://eips.ethereum.org/EIPS/eip-20.
    """

    names = [
        "name",
        "symbol",
        "decimals",
        "totalSupply",
        "balanceOf",
        "transfer",
        "transferFrom",
        "approve",
        "allowance",
    ]

    return Contracts().with_all_function_names(names)
