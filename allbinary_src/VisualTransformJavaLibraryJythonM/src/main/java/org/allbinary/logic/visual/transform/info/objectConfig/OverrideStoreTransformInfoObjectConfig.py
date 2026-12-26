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
# package org.allbinary.logic.visual.transform.info.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.visual.transform.info.objectConfig.GenericStoreTransformInfoObjectConfig import GenericStoreTransformInfoObjectConfig


@java_inherited_overloads
class OverrideStoreTransformInfoObjectConfig(GenericStoreTransformInfoObjectConfig):

    def __init__(self, *args):
        if len(args) == 2:
            OverrideStoreTransformInfoObjectConfig._constructor2(self, *args)
        elif len(args) == 3:
            OverrideStoreTransformInfoObjectConfig._constructor3(self, *args)
        elif len(args) == 4:
            OverrideStoreTransformInfoObjectConfig._constructor4(self, *args)
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface")
    def _constructor2(self, abeClientInformation, transformInfoInterface):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(OverrideStoreTransformInfoObjectConfig, self).__init__(abeClientInformation, transformInfoInterface)
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", document="Document")
    def _constructor3(self, abeClientInformation, transformInfoInterface, document):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Document import Document
        super(OverrideStoreTransformInfoObjectConfig, self).__init__(abeClientInformation, transformInfoInterface, document)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", name="str", type_="str")
    def _constructor4(self, abeClientInformation, transformInfoInterface, name, type_):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(OverrideStoreTransformInfoObjectConfig, self).__init__(abeClientInformation, transformInfoInterface, name, type_)
        self.setDocument(self.generate(self.toXmlDoc()))
    

    # throws Exception
    @java_hints(objectConfigDocument="Document")
    def generate(self, objectConfigDocument):
        from ab.org.w3c.dom.Document import Document
        newObjectConfigDocument = java_super_call(super(OverrideStoreTransformInfoObjectConfig, self), "generate", objectConfigDocument)
        return newObjectConfigDocument
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document


