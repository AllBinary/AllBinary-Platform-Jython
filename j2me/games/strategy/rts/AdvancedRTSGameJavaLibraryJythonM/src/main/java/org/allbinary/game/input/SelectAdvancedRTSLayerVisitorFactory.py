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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.SelectRTSLayerVisitorFactoryInterface import SelectRTSLayerVisitorFactoryInterface


class SelectAdvancedRTSLayerVisitorFactory(SelectRTSLayerVisitorFactoryInterface):
    instance = None
    

    @staticmethod
    def getInstance():
        return SelectAdvancedRTSLayerVisitorFactory.instance
    

    def __init__(self):
        pass
    

    def create(self, selectedRTSLayersPlayerGameInput):
        from ab.org.allbinary.game.input.SelectAdvancedRTSLayerVisitor import SelectAdvancedRTSLayerVisitor
        from ab.org.allbinary.logic.util.visitor.Visitor import Visitor
        return SelectAdvancedRTSLayerVisitor(selectedRTSLayersPlayerGameInput)
# from org.allbinary.logic.util.visitor.Visitor import Visitor


def _SelectAdvancedRTSLayerVisitorFactory_instance():
    return SelectAdvancedRTSLayerVisitorFactory()

lazy_static(SelectAdvancedRTSLayerVisitorFactory, "instance", _SelectAdvancedRTSLayerVisitorFactory_instance)

