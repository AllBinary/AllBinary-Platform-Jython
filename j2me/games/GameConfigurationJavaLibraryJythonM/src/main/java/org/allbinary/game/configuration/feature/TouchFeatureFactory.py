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
# package org.allbinary.game.configuration.feature

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class TouchFeatureFactory(object):
    instance = None

    def _init_fields(self):
        self.TOUCH_ENABLED = TouchFeature("Touch Enabled")
        self.SHOW_SCREEN_BUTTONS = TouchFeature("Show")
        self.AUTO_HIDE_SHOW_SCREEN_BUTTONS = TouchFeature("Auto Hide (One Level)")
        self.HIDE_SCREEN_BUTTONS = TouchFeature("Hide")
    

    @staticmethod
    def getInstance():
        return TouchFeatureFactory.instance
    

    def __init__(self):
        TouchFeatureFactory._init_fields(self)
from ab.org.allbinary.game.configuration.feature.TouchFeature import TouchFeature


def _TouchFeatureFactory_instance():
    return TouchFeatureFactory()

lazy_static(TouchFeatureFactory, "instance", _TouchFeatureFactory_instance)

