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
# package org.allbinary.game.gd.resource

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GDLazyResources(object):
    instance = None

    def _init_fields(self):
        self.imageResourceWidthArray = []
        self.imageResourceHeightArray = []
        self.requiredResourcesBeforeLoadingArray = []

    def __init__(self):
        GDLazyResources._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GDLazyResources.instance


def _GDLazyResources_instance():
    return GDLazyResources()

lazy_static(GDLazyResources, "instance", _GDLazyResources_instance)

