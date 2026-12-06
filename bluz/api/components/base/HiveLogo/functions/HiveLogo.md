[**TypeDoc API**](../../../../index.md)

***

[TypeDoc API](../../../../index.md) / [components/base/HiveLogo](../index.md) / HiveLogo

# Function: HiveLogo()

> **HiveLogo**(`__namedParameters`): `Element`

Defined in: [ui/src/components/base/HiveLogo.tsx:18](https://github.com/Ramot-systems-inc/Bluz/blob/dec51316c7096013cbb2c39bec3d45ad88ebd7ad/ui/src/components/base/HiveLogo.tsx#L18)

Hive logo, drawn inline.

There used to be a "runtime" variant that loaded `/static/icon.svg` from the
Hive server. Where Hive does not serve it, every render fired two failing
(404) requests: an Image probe plus the <img> itself. Removed (#1078).

## Parameters

### \_\_namedParameters

[`HiveLogoProps`](../type-aliases/HiveLogoProps.md)

## Returns

`Element`
