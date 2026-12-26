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
# package org.allbinary.business.context.modules.storefront.statistics.orders.history

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class StoreFrontOrdersHistoryStatisticsData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "STOREFRONT_ORDERS_HISTORY_STATISTICS_NAME"
        self.NUMBEROFORDERS = "STOREFRONT_ORDERS_HISTORY_STATISTICS_NUMBER_OF_ORDERS"
        self.SUBTOTAL = "STOREFRONT_ORDERS_HISTORY_STATISTICS_SUBTOTAL"
        self.SHIPPINGCOST = "STOREFRONT_ORDERS_HISTORY_STATISTICS_SHIPPINGCOST"
        self.TAXES = "STOREFRONT_ORDERS_HISTORY_STATISTICS_TAXES"
        self.TOTAL = "STOREFRONT_ORDERS_HISTORY_STATISTICS_TOTAL"
    

    @staticmethod
    def getInstance():
        return StoreFrontOrdersHistoryStatisticsData.instance
    

    def __init__(self):
        StoreFrontOrdersHistoryStatisticsData._init_fields(self)


def _StoreFrontOrdersHistoryStatisticsData_instance():
    return StoreFrontOrdersHistoryStatisticsData()

lazy_static(StoreFrontOrdersHistoryStatisticsData, "instance", _StoreFrontOrdersHistoryStatisticsData_instance)

