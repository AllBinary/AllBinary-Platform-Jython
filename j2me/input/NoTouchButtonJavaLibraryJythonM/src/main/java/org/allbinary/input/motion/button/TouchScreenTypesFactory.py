# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class TouchScreenTypesFactory(object):
    instance = None

    def _init_fields(self):
        self.FINGER = TouchScreenType("Finger")
        self.NOTOUCH = TouchScreenType("No Touch")
        self.STYLUS = TouchScreenType("Stylus")
        self.UNDEFINED = TouchScreenType("Undefined")

    def __init__(self):
        TouchScreenTypesFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return TouchScreenTypesFactory.instance
from ab.org.allbinary.input.motion.button.TouchScreenType import TouchScreenType


def _TouchScreenTypesFactory_instance():
    return TouchScreenTypesFactory()

lazy_static(TouchScreenTypesFactory, "instance", _TouchScreenTypesFactory_instance)

