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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AnimationBehaviorFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return AnimationBehaviorFactory.instance
    

    def getOrCreateInstance(self):
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        return AnimationBehavior.getInstance()


def _AnimationBehaviorFactory_instance():
    return AnimationBehaviorFactory()

lazy_static(AnimationBehaviorFactory, "instance", _AnimationBehaviorFactory_instance)

