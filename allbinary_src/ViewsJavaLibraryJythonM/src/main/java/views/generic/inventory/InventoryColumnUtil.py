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
# package views.generic.inventory

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InventoryColumnUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()

    def __init__(self):
        InventoryColumnUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return InventoryColumnUtil.instance
    

    @java_hints(inventoryEntity="InventoryEntity", category="str", column="str")
    def getColumnWhereLike(self, inventoryEntity, category, column):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        self.logUtil.putF("Start Category: " + (category if category is not None else "null"), self, "getKeywords")
        keywords = BasicArrayListD()
        vectorOfHashMaps = inventoryEntity.getAllRows()
        size = vectorOfHashMaps.size()
        for index in range(0, size):
            hashMap = vectorOfHashMaps.get(index)
            categoryName = hashMap.get(self.basicItemData.CATEGORY)
            if not (StringValidationUtil.getInstance().isEmpty(categoryName)) and categoryName.startswith(category):
                keywords.add(hashMap.get(column))
        return keywords
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil


def _InventoryColumnUtil_instance():
    return InventoryColumnUtil()

lazy_static(InventoryColumnUtil, "instance", _InventoryColumnUtil_instance)

