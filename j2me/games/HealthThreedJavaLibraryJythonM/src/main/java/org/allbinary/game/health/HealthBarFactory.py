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
# package org.allbinary.game.health

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class HealthBarFactory(object):
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer", healthInterface="Health", location="int", direction="int")
    def getInstance(self, layerInterface, healthInterface, location, direction):
        from ab.org.allbinary.game.health.HealthBar import HealthBar
        from ab.org.allbinary.game.health.HealthBarTwodAnimation import HealthBarTwodAnimation
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.health.HealthBar import HealthBar
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
        from ab.org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        if java_predicate(OpenGLFeatureUtil.getInstance(), "isAnyThreed"):
            featuredAnimationInterfaceFactoryInterfaceFactory = FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance()
            healthBarAnimationInterfaceFactory = featuredAnimationInterfaceFactoryInterfaceFactory.get(Health.NAME)
            return HealthBar(layerInterface, healthInterface, healthBarAnimationInterfaceFactory.getInstanceByLocation(layerInterface, location), direction)
        else:
            return HealthBar(layerInterface, healthInterface, HealthBarTwodAnimation(layerInterface, location), direction)
# from org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
# from org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


