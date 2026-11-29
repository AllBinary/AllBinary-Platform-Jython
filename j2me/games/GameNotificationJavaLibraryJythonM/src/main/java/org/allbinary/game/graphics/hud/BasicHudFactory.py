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
# package org.allbinary.game.graphics.hud

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicHudFactory(object):
    instance = None

    def _init_fields(self):
        self.DIRECTION_EXCEPTION = "Only Horizontal Direction is Allowed Currently"
        self.VERTICAL = 0
        self.HORIZONTAL = 1
        self.BOTTOMLEFT = 0
        self.BOTTOMRIGHT = 1
        self.TOPLEFT = 2
        self.TOPRIGHT = 3
        self.BOTTOMCENTER = 4
        self.TOPCENTER = 5
        self.ABSOLUTE = 6
    

    @staticmethod
    def getInstance():
        return BasicHudFactory.instance
    

    def __init__(self):
        BasicHudFactory._init_fields(self)


def _BasicHudFactory_instance():
    return BasicHudFactory()

lazy_static(BasicHudFactory, "instance", _BasicHudFactory_instance)

