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
# package tags.generic.address.shipping

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.tags.StoreValidationTransformTag import StoreValidationTransformTag


@java_inherited_overloads
class ShippingAddressTag(StoreValidationTransformTag):
    def _java_defaults(self):
        vars(self).setdefault("value", None)

    def _init_fields(self):
        if "value" not in vars(self): self.value = None
    

    def __init__(self):
        ShippingAddressTag._java_defaults(self)
        super(ShippingAddressTag, self).__init__()
        ShippingAddressTag._init_fields(self)
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        try:
            if self.getCommand() is not None:
                if self.getCommand().compareTo(GLOBALS2.VIEW) == 0:
                    self.setName("Basic Shipping Address View")
                    self.setObjectFile("views.generic.address.shipping.ViewShippingAddressesView")
                elif self.getCommand().compareTo(GLOBALS2.EDIT) == 0:
                    self.setName("Basic Shipping Address View")
                    self.setObjectFile("views.generic.address.shipping.EditShippingAddressesView")
                elif self.getCommand().compareTo(GLOBALS2.NEW) == 0:
                    self.setName("Basic Shipping Address View")
                    self.setObjectFile("views.generic.address.shipping.NewShippingAddressesView")
                elif self.getCommand().compareTo(self.commonStrings.INSERT) == 0:
                    self.setName("Basic Shipping Address View")
                    self.setObjectFile("views.generic.address.shipping.AddShippingAddressesView")
                elif self.getCommand().compareTo(self.commonStrings.DELETE) == 0:
                    self.setName("Basic Shipping Address View")
                    self.setObjectFile("views.generic.address.shipping.DeleteShippingAddressesView")
                elif self.getCommand().compareTo(ShippingAddressData.SELECT) == 0:
                    self.setName("Basic Shipping Address View")
                    self.setObjectFile("views.generic.address.shipping.SelectShippingAddressesView")
                elif self.getCommand().compareTo(ShippingAddressData.SETTOBILLINGADDRESS) == 0:
                    self.setName("Basic Shipping Address View")
                    self.setObjectFile("views.generic.address.shipping.SetShippingAddressesView")
                else:
                    raise Exception("No Such View Command: " + unicode(self.getCommand()))
                return java_super_call(super(ShippingAddressTag, self), "doStartTag")
            raise Exception("Command Null")
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from javax.servlet.jsp.JspTagException import JspTagException
# from org.allbinary.business.user.address.ShippingAddressData import ShippingAddressData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.globals.GLOBALS2 import GLOBALS2


