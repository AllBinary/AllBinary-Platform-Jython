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
# package org.allbinary.business.advertisement

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class Advertisements(object):

    def _init_fields(self):
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.bannerList = BasicArrayListD()
        self.pageList = BasicArrayListD()
        self.myRandomFactory = MyRandomFactory.getInstance()

    def __init__(self):
        Advertisements._init_fields(self)
    

    @java_hints(advertisementProcessorInterface="AdvertisementProcessorInterface")
    def addPage(self, advertisementProcessorInterface):
        if not (self.pageList.contains(advertisementProcessorInterface)):
            self.pageList.add(advertisementProcessorInterface)
    

    def startRandomPage(self):
        size = self.pageList.size()
        if size > 0:
            random = self.myRandomFactory.getAbsoluteNextInt(size)
            advertisementProcessorInterface = self.pageList.objectArray[random]
            advertisementProcessorInterface.start()
    

    def processRandomPage(self):
        from ab.org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil
        if java_predicate(LockedUtil.getInstance(), "isLocked"):
            size = self.pageList.size()
            if size > 0:
                random = self.myRandomFactory.getAbsoluteNextInt(size)
                advertisementProcessorInterface = self.pageList.objectArray[random]
                advertisementProcessorInterface.process()
    

    def stopAllPage(self):
        index = self.pageList.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            advertisementProcessorInterface = self.pageList.objectArray[index]
            advertisementProcessorInterface.stop()
    

    @java_hints(advertisementProcessorInterface="AdvertisementProcessorInterface")
    def addBanner(self, advertisementProcessorInterface):
        if not (self.bannerList.contains(advertisementProcessorInterface)):
            self.bannerList.add(advertisementProcessorInterface)
    

    def startAll(self):
        index = self.bannerList.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            advertisementProcessorInterface = self.bannerList.objectArray[index]
            advertisementProcessorInterface.start()
    

    def stopAllBanner(self):
        index = self.bannerList.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            advertisementProcessorInterface = self.bannerList.objectArray[index]
            advertisementProcessorInterface.stop()
    

    @java_hints(index="int")
    def getBanner(self, index):
        advertisementProcessorInterface = self.bannerList.objectArray[index]
        return advertisementProcessorInterface
    

    def stopAll(self):
        self.stopAllBanner()
        self.stopAllPage()
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.logic.system.security.licensing.LockedUtil import LockedUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


