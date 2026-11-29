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
# package org.allbinary.business.advertisement.area

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AdvertisementAreaData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "ADVERTISEMENT_NAME"
        self.DESCRIPTION = "ADVERTISEMENT_DESCRIPTION"
        self.CONSTRAINTS = "ADVERTISEMENT_CONSTRAINTS"
    

    @staticmethod
    def getInstance():
        return AdvertisementAreaData.instance
    

    def __init__(self):
        AdvertisementAreaData._init_fields(self)


def _AdvertisementAreaData_instance():
    return AdvertisementAreaData()

lazy_static(AdvertisementAreaData, "instance", _AdvertisementAreaData_instance)

