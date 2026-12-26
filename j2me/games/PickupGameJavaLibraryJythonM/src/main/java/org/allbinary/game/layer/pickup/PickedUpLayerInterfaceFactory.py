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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryBase import PickedUpLayerInterfaceFactoryBase


@java_inherited_overloads
class PickedUpLayerInterfaceFactory(PickedUpLayerInterfaceFactoryBase):
    def _java_defaults(self):
        vars(self).setdefault("pickedUpLayerType", None)
        vars(self).setdefault("iconLayer", None)
        vars(self).setdefault("animationInterface", None)

    def _init_fields(self):
        if "pickedUpLayerType" not in vars(self): self.pickedUpLayerType = None
        if "iconLayer" not in vars(self): self.iconLayer = None
        if "animationInterface" not in vars(self): self.animationInterface = None
    

    @java_hints(pickeUpLayerType="PickedUpLayerType", iconLayer="IconLayer", animationInterface="Animation")
    def __init__(self, pickeUpLayerType, iconLayer, animationInterface):
        PickedUpLayerInterfaceFactory._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        super(PickedUpLayerInterfaceFactory, self).__init__()
        PickedUpLayerInterfaceFactory._init_fields(self)
        self.pickedUpLayerType = pickeUpLayerType
        self.animationInterface = animationInterface
        self.iconLayer = iconLayer
    

    def getIconLayer(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return self.iconLayer
    

    def getAnimationInterface(self):
        from ab.org.allbinary.animation.Animation import Animation
        return self.animationInterface
    

    def getPickedUpLayerType(self):
        return self.pickedUpLayerType
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


