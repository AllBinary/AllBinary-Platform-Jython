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
# package org.allbinary.logic.system.hardware.linux

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PCComponentFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.hardware.components.ComponentFactory import ComponentFactory
        self.logUtil = LogUtil.getInstance()
        self.componentFactory = ComponentFactory.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return PCComponentFactory.instance
    

    def __init__(self):
        PCComponentFactory._init_fields(self)
    

    @java_hints(component="str", componentData="str")
    def getInstance_j2(self, component, componentData):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
        from ab.org.allbinary.logic.system.hardware.components.linux.Bridge import Bridge
        from ab.org.allbinary.logic.system.hardware.components.linux.Ethernet import Ethernet
        from ab.org.allbinary.logic.system.hardware.components.linux.HardDriveController import HardDriveController
        from ab.org.allbinary.logic.system.hardware.components.linux.Media import Media
        from ab.org.allbinary.logic.system.hardware.components.linux.PCI import PCI
        from ab.org.allbinary.logic.system.hardware.components.linux.Unknown import Unknown
        from ab.org.allbinary.logic.system.hardware.components.linux.Usb import Usb
        from ab.org.allbinary.logic.system.hardware.components.linux.Video import Video
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            if component is not None:
                if java_compare_to(component, unicode(self.componentFactory.ETHERNET)) == 0:
                    return Ethernet(componentData)
                elif java_compare_to(component, unicode(self.componentFactory.BRIDGE)) == 0:
                    return Bridge(componentData)
                elif java_compare_to(component, unicode(self.componentFactory.IDE)) == 0:
                    return HardDriveController(componentData)
                elif java_compare_to(component, unicode(self.componentFactory.MULTIMEDIA)) == 0:
                    return Media(componentData)
                elif java_compare_to(component, unicode(self.componentFactory.SCSI)) == 0:
                    return HardDriveController(componentData)
                elif java_compare_to(component, unicode(self.componentFactory.USB)) == 0:
                    return Usb(componentData)
                elif java_compare_to(component, unicode(self.componentFactory.VGA)) == 0:
                    return Video(componentData)
                elif java_compare_to(component, unicode(self.componentFactory.PCI)) == 0:
                    return PCI(componentData)
            return Unknown(componentData)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().FACTORYERROR):
                self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
            return Unknown(commonStrings.EXCEPTION)

    def getInstance(self=None, *args):
        if self is None and not args: return PCComponentFactory.getInstance_j0()
        implementation = PCComponentFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, PCComponentFactory)(*args)
        return super(PCComponentFactory, self).getInstance(*args)
    

    @java_hints(component="str")
    def getComponentType(self, component):
        from ab.org.allbinary.logic.system.hardware.components.linux.PCI import PCI
        if component.find(unicode(self.componentFactory.ETHERNET)) >= 0:
            return unicode(self.componentFactory.ETHERNET)
        elif component.find(unicode(self.componentFactory.BRIDGE)) >= 0:
            return unicode(self.componentFactory.BRIDGE)
        elif component.find(unicode(self.componentFactory.IDE)) >= 0:
            return unicode(self.componentFactory.IDE)
        elif component.find(unicode(self.componentFactory.MULTIMEDIA)) >= 0:
            return unicode(self.componentFactory.MULTIMEDIA)
        elif component.find(unicode(self.componentFactory.SCSI)) >= 0:
            return unicode(self.componentFactory.SCSI)
        elif component.find(unicode(self.componentFactory.USB)) >= 0:
            return unicode(self.componentFactory.USB)
        elif component.find(unicode(self.componentFactory.VGA)) >= 0:
            return unicode(self.componentFactory.VGA)
        elif java_compare_to(component, unicode(self.componentFactory.PCI)) == 0:
            return unicode(self.componentFactory.PCI)
        return unicode(self.componentFactory.UNKNOWN)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.system.hardware.components.ComponentFactory import ComponentFactory
# from org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
# from org.allbinary.logic.system.hardware.components.linux.Bridge import Bridge
# from org.allbinary.logic.system.hardware.components.linux.Ethernet import Ethernet
# from org.allbinary.logic.system.hardware.components.linux.HardDriveController import HardDriveController
# from org.allbinary.logic.system.hardware.components.linux.Media import Media
# from org.allbinary.logic.system.hardware.components.linux.PCI import PCI
# from org.allbinary.logic.system.hardware.components.linux.Unknown import Unknown
# from org.allbinary.logic.system.hardware.components.linux.Usb import Usb
# from org.allbinary.logic.system.hardware.components.linux.Video import Video
# from org.allbinary.string.CommonStrings import CommonStrings


def _PCComponentFactory_instance():
    return PCComponentFactory()

lazy_static(PCComponentFactory, "instance", _PCComponentFactory_instance)

