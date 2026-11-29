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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class TouchScreenTypeFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return TouchScreenTypeFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.input.motion.button.TouchScreenFactory import TouchScreenFactory
        touchScreenFactory = TouchScreenFactory.getInstance()
        touchScreenFactory.setTouch(False)


def _TouchScreenTypeFactory_instance():
    return TouchScreenTypeFactory()

lazy_static(TouchScreenTypeFactory, "instance", _TouchScreenTypeFactory_instance)

