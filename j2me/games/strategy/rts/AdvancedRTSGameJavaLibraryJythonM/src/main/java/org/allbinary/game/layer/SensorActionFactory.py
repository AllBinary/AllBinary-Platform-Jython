# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class SensorActionFactory(object):
    instance = None

    def _init_fields(self):
        self.ATTACK = SensorAction("Attack")
        self.EVADE = SensorAction("Evade")
    

    @staticmethod
    def getInstance():
        return SensorActionFactory.instance
    

    def __init__(self):
        SensorActionFactory._init_fields(self)
from ab.org.allbinary.game.layer.SensorAction import SensorAction


def _SensorActionFactory_instance():
    return SensorActionFactory()

lazy_static(SensorActionFactory, "instance", _SensorActionFactory_instance)

