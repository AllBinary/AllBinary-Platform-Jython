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
# package org.allbinary.game.ag.layer.hud.basic

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class HudResources(object):
    instance = None

    def _init_fields(self):
        self.RESOURCE_LIFE = "/hud_life_10_by_10.png"
        self.RESOURCE_HEALTH = "/hud_health_10_by_10.png"
    

    @staticmethod
    def getInstance():
        return HudResources.instance
    

    def __init__(self):
        HudResources._init_fields(self)


def _HudResources_instance():
    return HudResources()

lazy_static(HudResources, "instance", _HudResources_instance)

