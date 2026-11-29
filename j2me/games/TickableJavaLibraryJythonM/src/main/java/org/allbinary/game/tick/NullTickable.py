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
# package org.allbinary.game.tick

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.tick.TickableInterface import TickableInterface


class NullTickable(TickableInterface):
    SINGLETON = None

    def _init_fields(self):
        self.NAME = "NulLTickable"

    def __init__(self):
        NullTickable._init_fields(self)
    

    @staticmethod
    def getInstance():
        return NullTickable.SINGLETON
    

    # throws Exception
    def processTick(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    def getName(self):
        return self.NAME
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


def _NullTickable_SINGLETON():
    return NullTickable()

lazy_static(NullTickable, "SINGLETON", _NullTickable_SINGLETON)

