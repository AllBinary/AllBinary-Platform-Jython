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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class AdvertisementAreaInterface(object):
    

    def getName(self):
        raise NotImplementedError()
    

    def getStoreName(self):
        raise NotImplementedError()
    

    def getDescription(self):
        raise NotImplementedError()
    

    def getConstraints(self):
        raise NotImplementedError()
    

    def getCampaign(self):
        raise NotImplementedError()
    

    @java_hints(name="str")
    def setName(self, name):
        raise NotImplementedError()
    

    @java_hints(storeName="str")
    def setStoreName(self, storeName):
        raise NotImplementedError()
    

    @java_hints(description="str")
    def setDescription(self, description):
        raise NotImplementedError()
    

    @java_hints(advertisementConstraintsInterface="AdvertisementAreaConstraintsInterface")
    def setConstraints(self, advertisementConstraintsInterface):
        raise NotImplementedError()
    

    @java_hints(campaign="str")
    def setCampaign(self, campaign):
        raise NotImplementedError()


