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
# package org.allbinary.game.layer.unit

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class DecalAnimationInterfaceFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return DecalAnimationInterfaceFactory.instance
    

    # throws Exception
    def getAnimationFactory(self, basicGameResources, basicColor):
        from ab.org.allbinary.game.layer.resources.BasicGameResources import BasicGameResources
        from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.animation.NullRotationAnimationFactory import NullRotationAnimationFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        animationInterfaceFactoryInterface = None
        if basicColor == BasicColorFactory.getInstance().RED:
            animationInterfaceFactoryInterface = FeaturedAnimationInterfaceFactoryInterfaceFactory.getInstance().get(basicGameResources.RESOURCE)
        else:
            animationInterfaceFactoryInterface = NullRotationAnimationFactory.getFactoryInstance()
        return animationInterfaceFactoryInterface
# from org.allbinary.game.layer.resources.BasicGameResources import BasicGameResources
# from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
# from org.allbinary.animation.FeaturedAnimationInterfaceFactoryInterfaceFactory import FeaturedAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.animation.NullRotationAnimationFactory import NullRotationAnimationFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


def _DecalAnimationInterfaceFactory_instance():
    return DecalAnimationInterfaceFactory()

lazy_static(DecalAnimationInterfaceFactory, "instance", _DecalAnimationInterfaceFactory_instance)

