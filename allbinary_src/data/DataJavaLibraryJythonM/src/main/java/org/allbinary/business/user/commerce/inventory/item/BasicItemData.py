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
# package org.allbinary.business.user.commerce.inventory.item

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicItemData(object):
    instance = None

    def _init_fields(self):
        self.ITEM = "BASICITEM"
        self.TOTAL = "BASICITEM_TOTAL"
        self.ID = "BASICITEM_ID"
        self.NUMBER = "BASICITEM_NUMBER"
        self.INBASKETS = "BASICITEM_IN_BASKETS"
        self.WEIGHT = "BASICITEM_WEIGHT"
        self.NEWORUSED = "BASICITEM_NEW_OR_USED"
        self.SUMMARY = "BASICITEM_SUMMARY"
        self.DISTRIBUTOR = "BASICITEM_DISTRIBUTOR"
        self.IDUSEDBYDISTRIBUTOR = "BASICITEM_IDUSEDBYDISTRIBUTOR"
        self.PRODUCEDBY = "BASICITEM_PRODUCEDBY"
        self.PRODUCTIONDATE = "BASICITEM_PRODUCTIONDATE"
        self.STARTPRODUCTIONDATE = "BASICITEM_STARTPRODUCTIONDATE"
        self.DESCRIPTION = "BASICITEM_DESCRIPTION"
        self.KEYWORDS = "BASICITEM_KEYWORDS"
        self.CATEGORY = "BASICITEM_CATEGORY"
        self.TYPE = "BASICITEM_TYPE"
        self.IMAGE = "BASICITEM_IMG"
        self.SMALLIMAGE = "BASICITEM_SMALL_IMG"
        self.MEDIUMIMAGE = "BASICITEM_MEDIUM_IMG"
        self.LARGEIMAGE = "BASICITEM_LARGE_IMG"
        self.PRICE = "BASICITEM_PRICE"
        self.COMMENT = "BASICITEM_COMMENT"
        self.CUSTOMS = "BASICITEM_CUSTOMS"
        self.DOWNLOADS = "BASICITEM_DOWNLOADS"
        self.GROUPS = "BASICITEM_GROUPS"
        self.OPTIONS = "BASICITEM_OPTIONS"
        self.PERMISSIONS = "BASICITEM_PERMISSIONS"
        self.SPECIALS = "BASICITEM_SPECIALS"

    def __init__(self):
        BasicItemData._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BasicItemData.instance


def _BasicItemData_instance():
    return BasicItemData()

lazy_static(BasicItemData, "instance", _BasicItemData_instance)

