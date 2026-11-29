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
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OrthogonalLightingOpenGLProcessorFactory(object):
    instance = None

    def _init_fields(self):
        self.sceneLightingOrthogonalModeOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()
        self.sceneLightsOrthogonalModeOpenGLProcessor = NullOpenGLProcessorFactory.getInstance()

    def __init__(self):
        OrthogonalLightingOpenGLProcessorFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OrthogonalLightingOpenGLProcessorFactory.instance
from ab.org.allbinary.graphics.opengles.NullOpenGLProcessorFactory import NullOpenGLProcessorFactory


def _OrthogonalLightingOpenGLProcessorFactory_instance():
    return OrthogonalLightingOpenGLProcessorFactory()

lazy_static(OrthogonalLightingOpenGLProcessorFactory, "instance", _OrthogonalLightingOpenGLProcessorFactory_instance)

