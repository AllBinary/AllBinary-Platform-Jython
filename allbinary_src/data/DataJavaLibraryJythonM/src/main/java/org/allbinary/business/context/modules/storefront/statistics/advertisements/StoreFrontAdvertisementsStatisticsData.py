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
# package org.allbinary.business.context.modules.storefront.statistics.advertisements

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class StoreFrontAdvertisementsStatisticsData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "STOREFRONT_ADVERTISEMENTS_STATISTICS_NAME"
    

    @staticmethod
    def getInstance():
        return StoreFrontAdvertisementsStatisticsData.instance
    

    def __init__(self):
        StoreFrontAdvertisementsStatisticsData._init_fields(self)


def _StoreFrontAdvertisementsStatisticsData_instance():
    return StoreFrontAdvertisementsStatisticsData()

lazy_static(StoreFrontAdvertisementsStatisticsData, "instance", _StoreFrontAdvertisementsStatisticsData_instance)

