# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.SelectRTSLayerVisitorFactoryInterface import SelectRTSLayerVisitorFactoryInterface


class SelectRTSLayerVisitorFactory(SelectRTSLayerVisitorFactoryInterface):
    instance = None
    

    @staticmethod
    def getInstance():
        return SelectRTSLayerVisitorFactory.instance
    

    def __init__(self):
        pass
    

    @java_hints(selectedRTSLayersPlayerGameInput="SelectedRTSLayersPlayerGameInput")
    def create(self, selectedRTSLayersPlayerGameInput):
        from ab.org.allbinary.game.input.SelectRTSLayerVisitor import SelectRTSLayerVisitor
        from ab.org.allbinary.logic.util.visitor.Visitor import Visitor
        return SelectRTSLayerVisitor()
# from org.allbinary.logic.util.visitor.Visitor import Visitor


def _SelectRTSLayerVisitorFactory_instance():
    return SelectRTSLayerVisitorFactory()

lazy_static(SelectRTSLayerVisitorFactory, "instance", _SelectRTSLayerVisitorFactory_instance)

