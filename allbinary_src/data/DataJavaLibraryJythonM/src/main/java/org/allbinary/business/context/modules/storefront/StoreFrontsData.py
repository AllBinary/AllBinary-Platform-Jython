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
# package org.allbinary.business.context.modules.storefront

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class StoreFrontsData(object):
    instance = None

    def _init_fields(self):
        self.TYPE = "STOREFRONTS_TYPE"
        self.RETAIL = "STOREFRONTS_RETAIL"
        self.SUBSCRIPTION = "STOREFRONTS_SUBSCRIPTION"
        self.AUCTION = "STOREFRONTS_AUCTION"
        self.NEWS = "STOREFRONTS_NEWS"
        self.BLOG = "STOREFRONTS_BLOG"
        self.FORUM = "STOREFRONTS_FORUM"

    def __init__(self):
        StoreFrontsData._init_fields(self)
    

    @staticmethod
    def getInstance():
        return StoreFrontsData.instance


def _StoreFrontsData_instance():
    return StoreFrontsData()

lazy_static(StoreFrontsData, "instance", _StoreFrontsData_instance)

