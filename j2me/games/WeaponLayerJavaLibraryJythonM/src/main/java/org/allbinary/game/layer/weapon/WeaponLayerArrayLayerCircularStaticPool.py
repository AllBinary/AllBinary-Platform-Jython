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
# package org.allbinary.game.layer.weapon

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class WeaponLayerArrayLayerCircularStaticPool(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.MAX = 5
        self.circularIndexUtil = CircularIndexUtil.createInstance(self.MAX)
        self.WEAPONLAYER_ARRAY = [None] * (self.MAX * 2)
        self.TWO_WEAPONLAYER_ARRAY = [None] * (self.MAX)
        self.THREE_WEAPONLAYER_ARRAY = [None] * (self.MAX)

    def __init__(self):
        WeaponLayerArrayLayerCircularStaticPool._init_fields(self)
    

    @staticmethod
    def getInstance():
        return WeaponLayerArrayLayerCircularStaticPool.instance
    

    def init(self):
        for index in range(0, self.MAX):
            self.WEAPONLAYER_ARRAY[index] = [None] * (1)
            self.TWO_WEAPONLAYER_ARRAY[index] = [None] * (2)
            self.THREE_WEAPONLAYER_ARRAY[index] = [None] * (3)
        self.WEAPONLAYER_ARRAY = self.WEAPONLAYER_ARRAY
        self.TWO_WEAPONLAYER_ARRAY = self.TWO_WEAPONLAYER_ARRAY
        self.THREE_WEAPONLAYER_ARRAY = self.THREE_WEAPONLAYER_ARRAY
    

    def getWeaponLayerArrays(self, size):
        if size == 1:
            return self.WEAPONLAYER_ARRAY
        elif size == 2:
            return self.TWO_WEAPONLAYER_ARRAY
        elif size == 3:
            return self.THREE_WEAPONLAYER_ARRAY
        raise RuntimeError()
    

    # throws Exception
    def getInstanceArray(self, size):
        weaponLayerArray = self.getWeaponLayerArrays(size)[self.circularIndexUtil.getIndex()]
        self.circularIndexUtil.next()
        return weaponLayerArray
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


def _WeaponLayerArrayLayerCircularStaticPool_instance():
    return WeaponLayerArrayLayerCircularStaticPool()

lazy_static(WeaponLayerArrayLayerCircularStaticPool, "instance", _WeaponLayerArrayLayerCircularStaticPool_instance)

