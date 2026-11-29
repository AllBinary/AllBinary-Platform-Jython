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
# package org.allbinary.business.context.modules.storefront.statistics.orders

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class StoreFrontOrdersStatisticsData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "STOREFRONT_ORDERS_STATISTICS_NAME"
    

    @staticmethod
    def getInstance():
        return StoreFrontOrdersStatisticsData.instance
    

    def __init__(self):
        StoreFrontOrdersStatisticsData._init_fields(self)


def _StoreFrontOrdersStatisticsData_instance():
    return StoreFrontOrdersStatisticsData()

lazy_static(StoreFrontOrdersStatisticsData, "instance", _StoreFrontOrdersStatisticsData_instance)

