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
# package org.allbinary.game.ag.layer.pickup.life

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class LifeResources(object):
    SINGLETON = None

    def _init_fields(self):
        self.RESOURCE = "life_drop_20_by_20.png"
    

    def __init__(self):
        LifeResources._init_fields(self)
    

    @staticmethod
    def getInstance():
        return LifeResources.SINGLETON


def _LifeResources_SINGLETON():
    return LifeResources()

lazy_static(LifeResources, "SINGLETON", _LifeResources_SINGLETON)

