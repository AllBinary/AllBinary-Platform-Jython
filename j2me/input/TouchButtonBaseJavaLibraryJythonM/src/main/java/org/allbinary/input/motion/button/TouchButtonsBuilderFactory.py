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


class TouchButtonsBuilderFactory(object):
    NO_TOUCH_BUTTON_BUILDER_FACTORY = None
    

    def getInstance(self):
        from ab.org.allbinary.input.motion.button.NoButtonsTouchInputFactory import NoButtonsTouchInputFactory
        return NoButtonsTouchInputFactory.getInstance()


def _TouchButtonsBuilderFactory_NO_TOUCH_BUTTON_BUILDER_FACTORY():
    return TouchButtonsBuilderFactory()

lazy_static(TouchButtonsBuilderFactory, "NO_TOUCH_BUTTON_BUILDER_FACTORY", _TouchButtonsBuilderFactory_NO_TOUCH_BUTTON_BUILDER_FACTORY)

