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
# package org.allbinary.game.layer.resources

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OnDemandResources(object):
    NULL_ON_DEMAND_RESOURCES = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        OnDemandResources._init_fields(self)
    

    # throws Exception
    def waitFor(self):
        pass
    

    # throws Exception
    def init(self):
        pass
    

    # throws Exception
    def initAt(self, imageCache, resourceAnimationInterfaceFactoryInterfaceFactory, portion, loadingString, index):
        from ab.org.allbinary.animation.resource.BaseResourceAnimationInterfaceFactoryInterfaceFactory import BaseResourceAnimationInterfaceFactoryInterfaceFactory
        from ab.org.allbinary.image.ImageCache import ImageCache
        return 0
# from org.allbinary.animation.resource.BaseResourceAnimationInterfaceFactoryInterfaceFactory import BaseResourceAnimationInterfaceFactoryInterfaceFactory
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _OnDemandResources_NULL_ON_DEMAND_RESOURCES():
    return OnDemandResources()

lazy_static(OnDemandResources, "NULL_ON_DEMAND_RESOURCES", _OnDemandResources_NULL_ON_DEMAND_RESOURCES)

