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
# package org.allbinary.business.context.modules.storefront.statistics

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.context.modules.storefront.statistics.StoreFrontStatisticsInterface import StoreFrontStatisticsInterface


class RealTimeStoreFrontStatistics(StoreFrontStatisticsInterface):

    def _init_fields(self):
        if "storeFrontAdvertisementsStatisticsInterface" not in vars(self): self.storeFrontAdvertisementsStatisticsInterface = None
        if "storeFrontUsersStatisticsInterface" not in vars(self): self.storeFrontUsersStatisticsInterface = None
        if "storeFrontInventoryStatisticsInterface" not in vars(self): self.storeFrontInventoryStatisticsInterface = None
        if "storeFrontOrderHistoryStatisticsInterface" not in vars(self): self.storeFrontOrderHistoryStatisticsInterface = None
    

    @java_hints(storeFrontInterface="StoreFrontInterface")
    def __init__(self, storeFrontInterface):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatistics import StoreFrontAdvertisementsStatistics
        from ab.org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatisticsInterface import StoreFrontAdvertisementsStatisticsInterface
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatistics import StoreFrontInventoryStatistics
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsInterface import StoreFrontInventoryStatisticsInterface
        from ab.org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatistics import StoreFrontOrdersHistoryStatistics
        from ab.org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatisticsInterface import StoreFrontOrdersHistoryStatisticsInterface
        from ab.org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatistics import StoreFrontUsersStatistics
        from ab.org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsInterface import StoreFrontUsersStatisticsInterface
        RealTimeStoreFrontStatistics._init_fields(self)
        self.storeFrontAdvertisementsStatisticsInterface = StoreFrontAdvertisementsStatistics(storeFrontInterface)
        self.storeFrontUsersStatisticsInterface = StoreFrontUsersStatistics(storeFrontInterface)
        self.storeFrontInventoryStatisticsInterface = StoreFrontInventoryStatistics(storeFrontInterface)
        self.storeFrontOrderHistoryStatisticsInterface = StoreFrontOrdersHistoryStatistics(storeFrontInterface)
    

    def getAdvertisements(self):
        from ab.org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatisticsInterface import StoreFrontAdvertisementsStatisticsInterface
        return self.storeFrontAdvertisementsStatisticsInterface
    

    def getUsers(self):
        from ab.org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsInterface import StoreFrontUsersStatisticsInterface
        return self.storeFrontUsersStatisticsInterface
    

    def getInventory(self):
        from ab.org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsInterface import StoreFrontInventoryStatisticsInterface
        return self.storeFrontInventoryStatisticsInterface
    

    def getOrders(self):
        from ab.org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatisticsInterface import StoreFrontOrdersHistoryStatisticsInterface
        return self.storeFrontOrderHistoryStatisticsInterface
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatistics import StoreFrontAdvertisementsStatistics
# from org.allbinary.business.context.modules.storefront.statistics.advertisements.StoreFrontAdvertisementsStatisticsInterface import StoreFrontAdvertisementsStatisticsInterface
# from org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatistics import StoreFrontInventoryStatistics
# from org.allbinary.business.context.modules.storefront.statistics.inventory.StoreFrontInventoryStatisticsInterface import StoreFrontInventoryStatisticsInterface
# from org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatistics import StoreFrontOrdersHistoryStatistics
# from org.allbinary.business.context.modules.storefront.statistics.orders.history.StoreFrontOrdersHistoryStatisticsInterface import StoreFrontOrdersHistoryStatisticsInterface
# from org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatistics import StoreFrontUsersStatistics
# from org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsInterface import StoreFrontUsersStatisticsInterface


