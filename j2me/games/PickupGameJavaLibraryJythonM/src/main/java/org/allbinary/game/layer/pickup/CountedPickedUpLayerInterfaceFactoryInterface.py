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
# package org.allbinary.game.layer.pickup

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface


# Java interface
@java_inherited_overloads
class CountedPickedUpLayerInterfaceFactoryInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(PickedUpLayerInterfaceFactoryInterface, LayerInterfaceFactoryInterface))
    

    def getId(self):
        raise NotImplementedError()
    

    def getTotal(self):
        raise NotImplementedError()


