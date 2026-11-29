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
# package org.allbinary.logic.system.os

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem


@java_inherited_overloads
class NoOperatingSystem(GenericOperatingSystem):
    NO_OPERATING_SYSTEM = None
    

    def __init__(self):
        super(NoOperatingSystem, self).__init__()


def _NoOperatingSystem_NO_OPERATING_SYSTEM():
    from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
    return GenericOperatingSystem()

lazy_static(NoOperatingSystem, "NO_OPERATING_SYSTEM", _NoOperatingSystem_NO_OPERATING_SYSTEM)

