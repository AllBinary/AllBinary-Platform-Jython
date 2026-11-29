# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class RendererStateFactory(object):
    instance = None

    def _init_fields(self):
        self.loaded = False
        self.surfaceChanged = False

    def __init__(self):
        RendererStateFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RendererStateFactory.instance
    

    def setLoaded(self, loaded):
        self.loaded = loaded
    

    def isLoaded(self):
        return self.loaded
    

    def setSurfaceChanged(self, initialized):
        self.surfaceChanged = initialized
    

    def isSurfaceChanged(self):
        return self.surfaceChanged


def _RendererStateFactory_instance():
    return RendererStateFactory()

lazy_static(RendererStateFactory, "instance", _RendererStateFactory_instance)

