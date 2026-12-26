# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.business.context.modules.storefront.statistics.inventory

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsInterface import StoreFrontInventoryStatisticsInterface


class StoreFrontInventoryStatistics(StoreFrontInventoryStatisticsInterface):

    def _init_fields(self):
        if "totalNumberOfItems" not in vars(self): self.totalNumberOfItems = 0
        if "totalInventorySaleValueMoney" not in vars(self): self.totalInventorySaleValueMoney = None
    

    @java_hints(storeFrontInterface="StoreFrontInterface")
    def __init__(self, storeFrontInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityInterface import InventoryEntityInterface
        StoreFrontInventoryStatistics._init_fields(self)
        self.totalInventorySaleValueMoney = Money()
        inventoryEntityInterface = InventoryEntityFactory.getInstance().getInventoryEntityInstance()
        itemVector = inventoryEntityInterface.getItems(storeFrontInterface)
        size = itemVector.size()
        for index in range(0, size):
            itemInterface = itemVector.get(index)
            numberInStock = int(int(itemInterface.getNumber()))
            self.totalNumberOfItems = (_jw if [_jw for _jw in (self.totalNumberOfItems + numberInStock,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
            itemPriceMoney = itemInterface.getPrice()
            (getattr(itemPriceMoney, "multiply_j1_2", itemPriceMoney.multiply) if type(itemPriceMoney).__name__ == "Money" else itemPriceMoney.multiply)(numberInStock)
            (getattr(self.totalInventorySaleValueMoney, "add_j1_2", self.totalInventorySaleValueMoney.add) if type(self.totalInventorySaleValueMoney).__name__ == "Money" else self.totalInventorySaleValueMoney.add)(unicode(itemPriceMoney))
    

    def getNumber(self):
        return int(self.totalNumberOfItems)
    

    def getTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        return self.totalInventorySaleValueMoney
    

    def toHashMap(self):
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsData import StoreFrontInventoryStatisticsData
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsData import StoreFrontInventoryStatisticsData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(StoreFrontInventoryStatisticsData.getInstance().NUMBEROFITEMS, unicode(self.getNumber()))
        hashMap.put(StoreFrontInventoryStatisticsData.getInstance().TOTALVALUE, unicode(self.getTotal()))
        return hashMap
    

    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return None
    

    def getKey(self):
        return None
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityInterface import InventoryEntityInterface
# from org.allbinary.logic.StdUtil import StdUtil


