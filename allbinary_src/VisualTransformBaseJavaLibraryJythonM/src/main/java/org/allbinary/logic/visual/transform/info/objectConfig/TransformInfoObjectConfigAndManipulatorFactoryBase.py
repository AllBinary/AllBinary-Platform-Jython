# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.logic.visual.transform.info.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigAndManipulatorFactoryInterface import TransformInfoObjectConfigAndManipulatorFactoryInterface


class TransformInfoObjectConfigAndManipulatorFactoryBase(TransformInfoObjectConfigAndManipulatorFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        TransformInfoObjectConfigAndManipulatorFactoryBase._init_fields(self)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getInstance_j3_1(self, abeClientInformation, transformInfoInterface, objectConfigFileAbPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        raise RuntimeError()
    

    # throws Exception
    def getInstance_j2(self, abeClientInformation, transformInfoInterface):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        raise RuntimeError()
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getInstance_j3_2(self, abeClientInformation, transformInfoInterface, document):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        raise RuntimeError()

    def getInstance(self, *args):
        if len(args) == 3 and True and (args[0] is None or any(base.__name__ == "AbeClientInformationInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[1]).__mro__)) and (args[2] is None or any(base.__name__ == "AbPath" for base in type(args[2]).__mro__)):
            return TransformInfoObjectConfigAndManipulatorFactoryBase.__dict__["getInstance_j3_1"].__get__(self, TransformInfoObjectConfigAndManipulatorFactoryBase)(*args)
        if len(args) == 3:
            return TransformInfoObjectConfigAndManipulatorFactoryBase.__dict__["getInstance_j3_2"].__get__(self, TransformInfoObjectConfigAndManipulatorFactoryBase)(*args)
        implementation = TransformInfoObjectConfigAndManipulatorFactoryBase.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TransformInfoObjectConfigAndManipulatorFactoryBase)(*args)
        return super(TransformInfoObjectConfigAndManipulatorFactoryBase, self).getInstance(*args)
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document


