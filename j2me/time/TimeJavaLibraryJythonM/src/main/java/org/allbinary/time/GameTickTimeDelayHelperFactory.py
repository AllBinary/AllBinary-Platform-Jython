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
# package org.allbinary.time

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameTickTimeDelayHelperFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return GameTickTimeDelayHelperFactory.instance
    

    def __init__(self):
        pass


def _GameTickTimeDelayHelperFactory_instance():
    from ab.org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
    return GameTickTimeDelayHelper(-1)

lazy_static(GameTickTimeDelayHelperFactory, "instance", _GameTickTimeDelayHelperFactory_instance)

